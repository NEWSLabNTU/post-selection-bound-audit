"""CL514 section 2, bytecode time gate.  Saved records only.  (draft1/pyc_gate.py was never run; corrected after the pre-run review.)

Expected, written before the run: each of the 16 .pyc listed by I3 of the first 3.1 run has a ctime earlier than seed 2's start.
Threshold: the earliest saved start evidence: the send time (this PC), the start script's date line (241), the job's earliest t_ns (241).
All are pinned through seed 2's manifest.  DECISIONS.md:3 of CL128 records that the two clocks agreed.
rc 0 ALL_EARLIER; 10 NOT_EARLIER (the ruling says stop and report); 20 ERROR (stop).

usage: python -I -B pyc_gate.py"""
import datetime, hashlib, json, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
V31 = T5 + 'cl417_exposure_retraining/checks/20261122_supp09_s3/records/v31/'
CL128 = T5 + 'cl128_seed2_launch_241/'
TZ = datetime.timezone(datetime.timedelta(hours=8))
iso = lambda t: datetime.datetime.fromtimestamp(t, TZ).isoformat(timespec='milliseconds')
epoch = lambda s: datetime.datetime.fromisoformat(s).timestamp()


def bound(path, want):
    with open(path, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise ValueError('%s is %s, not %s' % (path, got, want))
    print('input', path.replace(T5, ''), got)
    return data


def gate():
    man = {}
    for ln in bound(CL128 + 'SHA256SUMS_CL128.txt', 'bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81').decode('utf-8').splitlines():
        if ln.strip():
            h, n = ln.split(None, 1)
            n = n.lstrip('*').strip()
            if n in man:
                raise ValueError('manifest names %s twice' % n)
            man[n] = h
    record = json.loads(bound(CL128 + 'evidence/start/run_record.json', man['evidence/start/run_record.json']).decode('utf-8'))
    if record['stdout_sha256'] != man['evidence/start/stdout.txt']:
        raise ValueError('record and manifest disagree on stdout')
    stdout = bound(CL128 + 'evidence/start/stdout.txt', man['evidence/start/stdout.txt']).decode('utf-8', 'replace')
    info = json.loads(bound(V31 + 'verify.json', '894be92a34335be0ba43a3ec4160e2d11752e31b553c9a63daf9883f5f1cf681').decode('utf-8'))
    collected = bound(V31 + 'collected.txt', '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8').decode('utf-8', 'replace').splitlines()
    rows = next(r['data'] for r in info['results'] if r['id'] == 'I3')
    saved = [ln.split('|')[1:] for ln in collected if ln.startswith('PYC|')]
    if len(rows) != 16 or sorted(rows) != sorted(saved):
        raise ValueError('I3 is not the 16 collector lines')
    server_date = re.findall(r'^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00)$', stdout, re.M)
    t_ns = [int(x) for x in re.findall(r'"t_ns": ?(\d+)', stdout)]
    if not server_date or not t_ns:
        raise ValueError('no server start evidence')
    starts = [('send_time_lower_bound_pc', epoch(record['start'])), ('start_script_date_241', epoch(server_date[0])), ('job_earliest_t_ns_241', min(t_ns) / 1e9)]
    for name, t in starts:
        print('seed2', name, iso(t))
    t0 = min(t for _, t in starts)
    print('threshold', iso(t0))
    late = 0
    for digest, ctime, path in sorted(rows, key=lambda r: r[2]):
        c = float(ctime)
        late += not c < t0
        print('%s ctime=%s before_threshold_by_s=%.3f sha=%s %s' % ('EARLIER' if c < t0 else 'NOT_EARLIER', iso(c), t0 - c, digest, path))
    print('observed_at', next(ln for ln in collected if ln.startswith('HOST|')).split('|')[2])
    print('not compared: unitraj/utils and every directory not searched; files that no longer existed at the observation; anything after it;')
    print('              whether executed bytecode equals its compiled source (a limit common to every formal training)')
    print('RESULT %s compared=%d not_earlier=%d' % ('NOT_EARLIER' if late else 'ALL_EARLIER', len(rows), late))
    return 10 if late else 0


if __name__ == '__main__':
    try:
        code = gate()
    except Exception as e:
        print('RESULT ERROR %r' % (e,))
        code = 20
    sys.exit(code)
