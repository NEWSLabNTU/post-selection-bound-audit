"""CL514 section 2, bytecode time gate.  Reads saved records only.

Expected, written before the run: each of the 16 .pyc listed by I3 of the first 3.1 run has a ctime earlier than seed 2's start.
Any one not earlier: stop and report.
Start time = the 'start' field of seed 2's send record: the script was sent then, so the job cannot have started before it.
Not compared: unitraj/utils and every directory the collector did not search; whether bytecode equals its compiled source.

usage: python -I -B pyc_gate.py"""
import datetime, hashlib, json, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
V31 = T5 + 'cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/'
START = T5 + 'cl128_seed2_launch_241/evidence/start/'
TZ = datetime.timezone(datetime.timedelta(hours=8))


def bound(path, want=None):
    with open(path, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if want and got != want:
        sys.exit('STOP: %s is %s' % (path, got))
    print('input', path.replace(T5, ''), got)
    return data


info = json.loads(bound(V31 + 'verify.json', '894be92a34335be0ba43a3ec4160e2d11752e31b553c9a63daf9883f5f1cf681').decode('utf-8'))
rows = next(r['data'] for r in info['results'] if r['id'] == 'I3')
collected = bound(V31 + 'collected.txt', '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8').decode('utf-8', 'replace')
saved = [ln.split('|')[1:] for ln in collected.splitlines() if ln.startswith('PYC|')]
record = json.loads(bound(START + 'run_record.json').decode('utf-8'))
bound(START + 'stdout.txt', record['stdout_sha256'])
t0 = datetime.datetime.fromisoformat(record['start']).timestamp()
iso = lambda t: datetime.datetime.fromtimestamp(t, TZ).isoformat(timespec='milliseconds')
print('seed2_start', record['start'], 'job_pid', record['job_pid'])
late = 0
for digest, ctime, path in sorted(rows, key=lambda r: r[2]):
    c = float(ctime)
    late += not c < t0
    print('%s ctime=%s before_start_by_s=%.3f sha=%s %s' % ('EARLIER' if c < t0 else 'NOT_EARLIER', iso(c), t0 - c, digest, path))
problems = []
if len(rows) != 16:
    problems.append('count %d, expected 16' % len(rows))
if sorted(rows) != sorted(saved):
    problems.append('I3 differs from the collector lines')
if late:
    problems.append('%d not earlier' % late)
print('RESULT %s compared=%d not_earlier=%d problems=%s' % ('STOP' if problems else 'ALL_EARLIER', len(rows), late, problems or 'none'))
sys.exit(1 if problems else 0)
