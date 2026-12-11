"""r2 of reconcile_real_score.py (3328497b): accepts digest-only entries from collect r2 (radii receipts and
INVALID_WINDOWS files, per section 2.3 of the Delta_WF release: digests only, bytes never copied or opened); the
radii check uses their digests. Nothing else changed.
Reconcile one CL1001 real scoring transaction on the PC (after seed 06's real_score_06_01 finish_transaction).
Reads the COLLECT_JSON line of the collect read, checks the log prefix and whole-log digests against the PC base,
writes the collected copies into records/real_score_sNN_01/ (open 'xb'), appends exactly the verified remote suffix
to T5/cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md only if the PC log still equals the base (otherwise stops,
both copies kept), writes RECONCILED.json, then checks the run. Receipts only: ACTIONS and WINDOWS stay on 241.
usage: python -B reconcile_real_score.py SEED COLLECT_SSH_LOG_N"""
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
d = TASK / f'records/real_score_s{nn}_01'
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
    if r.get('digest_only'):
        results[name] = r['sha256']
        continue
    raw = base64.b64decode(r['bytes'], validate=True)
    assert sha(raw) == r['sha256'], name
    dst = d / 'collected' / name
    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open('xb') as f:
        f.write(raw)
    results[name] = r['sha256']
with (d / 'log.suffix').open('xb') as f:
    f.write(suffix)
events = [json.loads(i) for i in suffix.decode('utf-8').splitlines() if i.startswith('{')]
form = json.loads((d / 'release_fields.json').read_bytes())
req = json.loads((d / 'request.json').read_bytes())
assert events and all(e['purpose'] == 'scoring' and e['formal_sha256'] == req['formal']['sha256'] and e['split'] == 'dev'
                      and e['certificate_sha256'] == req['certificate']['sha256'] for e in events), 'event fields differ'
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
           failure_files=data['failure_files'], pc_log=str(log.relative_to(T5)), reconciled_sha256=data['log_sha256'],
           reconciled_at=datetime.now().astimezone().isoformat())
with (d / 'RECONCILED.json').open('x', encoding='utf-8') as f:
    f.write(json.dumps(out, indent=2) + '\n')
print('EVENTS', json.dumps(events))
print('RECONCILED pc_log', data['log_sha256'])

c = d / 'collected'
rd = lambda p: (c / p).read_bytes() if (c / p).is_file() else None
js = lambda p: json.loads(rd(p)) if rd(p) is not None else None
rc = (rd('score.rc') or b'').decode().strip()
access, counts = js('primary/ACCESS.json'), js('primary/READ_COUNTS.json')
fp, fb, cp, cb = (js(f'{s}/{r}/RECEIPT.json') for s, r in (('primary', 'formal'), ('backup', 'formal'), ('primary', 'certificate'), ('backup', 'certificate')))
order = [json.loads(x)['stage'] for x in (rd('primary/ORDER.jsonl') or b'').decode().splitlines() if x.strip()]
slog = (rd('SCORE.log') or b'').decode()
checks = [
    ('score_rc_zero', rc == '0'),
    ('no_failure_files', data['failure_files'] == []),
    ('closed_after_reservation', events[-1]['event'] == 'closed' and len(events) == 2),
    ('access_opened_usable', bool(access) and access['number'] == events[0]['number'] and access['opened'] is True and access['usable'] is True
     and access['h5_sha256'] == req['h5_sha256'] and access['certificate_sha256'] == req['certificate']['sha256']),
    ('formal_receipt_passed_primary_equals_backup', bool(fp) and fp['status'] == 'passed' and fp['ledger_sha256'] == req['formal']['sha256']
     and rd('primary/formal/RECEIPT.json') == rd('backup/formal/RECEIPT.json')),
    ('certificate_receipt_passed_primary_equals_backup', bool(cp) and cp['status'] == 'passed' and cp['ledger_sha256'] == req['certificate']['sha256']
     and rd('primary/certificate/RECEIPT.json') == rd('backup/certificate/RECEIPT.json')),
    ('order', order == ['formal_committed', 'formal_radii_completed', 'certificate_committed', 'certificate_f3_committed']),
    ('radii_receipts_present', bool(results.get('primary/FORMAL_RADII_RECEIPT.json')) and bool(results.get('primary/CERTIFICATE_RADII_RECEIPT.json'))),
    ('read_counts', bool(counts) and counts['count'] == len(set(counts['windows']))),
    ('disposition_before_after', b'RESULT disposition before PASS' in (rd('disposition_before.out') or b'')
     and b'RESULT disposition after PASS' in (rd('disposition_after.out') or b'')),
    ('host_tmp3_absent_and_driver_done', 'TMP3_ABSENT' in slog and 'DRIVER_DONE rc=0' in slog)]
for name, ok in checks:
    print('CHECK', name, 'PASS' if ok else 'FAIL')
print('READ_COUNT', counts and counts['count'])
print('FORMAL_RECEIPT_SHA256', results.get('primary/formal/RECEIPT.json'))
print('CERTIFICATE_RECEIPT_SHA256', results.get('primary/certificate/RECEIPT.json'))
print('RESULT reconcile', 'PASS' if all(x[1] for x in checks) else 'FAIL')
