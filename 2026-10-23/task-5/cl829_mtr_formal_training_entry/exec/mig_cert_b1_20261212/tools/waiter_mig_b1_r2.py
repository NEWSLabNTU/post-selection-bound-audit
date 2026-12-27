"""CL1008 party A (MTR nuPlan) wait program for 142 GPU1.

b1 (MIG measurement, reply CL1017-18): the same program as the CL1008 waiter 239f8757; only the REAL defaults changed:
wf06_end_glob now names the Wayformer WOMD 07 end record, gpu_uuid is GPU0 (its MIG instance), readcheck_config is
launch_b1 (an earlier launch of this measurement), launch/launch_sha256/deadline/state_dir are b1's (r2: the r2 launch script).

Calls the r4 throughput launch script (original bytes, no arguments, inherited environment) at most once, as soon as
  C1 a Wayformer WOMD 06 run_end_record.json exists (glob below; not MTR's own 06),
  C2 GPU1 has no compute process (nvidia-smi query by UUID; any query failure counts as NOT free),
  C3 party B's 08 read-check config does not exist,
hold together at one poll.  Poll interval <= 20 s.  No call at or after the deadline (12-13 00:00 +08:00).
Single instance per state dir (flock); a 'called' marker in the state dir makes any later instance refuse to call.
Every outcome writes one final record to state/waiter.log (JSON lines) and the program exits.
Signals: none sent to anything except the program's own child (subprocess timeout, 1200 s).
usage (real):      /usr/bin/python3 -I -S -B waiter_tp_cl1008.py --mode real
usage (rehearsal): same with the stand-in overrides listed by --help; every override is logged in the START record.
usage (read-only): --dry-eval evaluates C1-C3 once with the given paths, prints them, never calls, takes no lock.
"""
import argparse
import datetime as dt
import fcntl
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

REAL = {
    'wf06_end_glob': '/tmp3/thsxw_wf/womd_v1/train/womd-s20261007-v1/runs/*/run_end_record.json',
    'readcheck_config': '/tmp3/thsxw_mtr_formal/throughput06_20261206/launch_b1',
    'launch': '/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r2/launch_mig_b1_r2.sh',
    'launch_sha256': '2439072aed56a5278d24eda0afeb7a5577c26cc159cc4bf01672709dc9d931b5',
    'gpu_query': 'nvidia-smi',
    'gpu_uuid': 'GPU-d675772b-2b14-5155-8855-14786b425f58',
    'poll_s': 15.0,
    'deadline': '2026-12-14T06:00:00+08:00',
    'state_dir': '/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_mig_b1_r2/state',
    'launch_timeout_s': 1200.0,
}
POLL_MAX = 20.0
HEARTBEAT_S = 600.0


def now_iso():
    return dt.datetime.now().astimezone().isoformat(timespec='milliseconds')


class Log:
    def __init__(self, path):
        self.path = path

    def write(self, event, **kw):
        row = {'t': now_iso(), 'unix': round(time.time(), 3), 'pid': os.getpid(), 'event': event}
        row.update(kw)
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(row, sort_keys=True) + '\n')
            f.flush()
            os.fsync(f.fileno())
        print(json.dumps(row, sort_keys=True), flush=True)


def gpu_apps(a):
    """Return (free, detail). free is True only when the query succeeded and listed no process."""
    if a.gpu_query.startswith('file:'):
        p = a.gpu_query[5:]
        if not os.path.isfile(p):
            return False, 'standin file absent'
        out = open(p, encoding='utf-8').read()
        return out.strip() == '', 'standin ' + repr(out.strip()[:80])
    if a.gpu_query != 'nvidia-smi':
        return False, 'unknown gpu_query ' + a.gpu_query
    try:
        r = subprocess.run(['nvidia-smi', '-i', a.gpu_uuid, '--query-compute-apps=pid', '--format=csv,noheader'],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=60)
    except Exception as e:  # query trouble never counts as free
        return False, 'query error %r' % (e,)
    if r.returncode != 0:
        return False, 'query rc %d stderr %r' % (r.returncode, r.stderr.strip()[:120])
    return r.stdout.strip() == '', 'apps %r' % r.stdout.strip()[:80]


def conditions(a):
    ends = sorted(glob.glob(a.wf06_end_glob))
    free, detail = gpu_apps(a)
    rc_present = os.path.exists(a.readcheck_config)
    return {'c1_wf06_end': bool(ends), 'c1_paths': ends[:3], 'c2_gpu1_free': free, 'c2_detail': detail,
            'c3_readcheck_absent': not rc_present}


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', choices=('real', 'rehearsal'), required=True)
    for k, v in REAL.items():
        ap.add_argument('--' + k.replace('_', '-'), type=type(v), default=v)
    ap.add_argument('--dry-eval', action='store_true')
    a = ap.parse_args()
    overrides = {k: getattr(a, k) for k in REAL if getattr(a, k) != REAL[k]}
    if a.dry_eval:
        print('DRY_EVAL ' + json.dumps({'t': now_iso(), 'mode': a.mode, 'overrides': overrides,
                                        'conditions': conditions(a)}, sort_keys=True), flush=True)
        return 0
    if a.mode == 'real' and overrides:
        print('REFUSE real mode with overrides %r' % sorted(overrides), flush=True)
        return 2
    os.makedirs(a.state_dir, exist_ok=True)
    log = Log(os.path.join(a.state_dir, 'waiter.log'))
    lock_f = open(os.path.join(a.state_dir, 'lock'), 'a')
    try:
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        log.write('SECOND_INSTANCE_EXIT', mode=a.mode)
        return 2
    deadline = dt.datetime.fromisoformat(a.deadline).timestamp()
    log.write('START', mode=a.mode, argv=sys.argv, overrides=overrides, params={k: getattr(a, k) for k in REAL},
              deadline_unix=deadline, python=sys.version.split()[0], cwd=os.getcwd())
    if a.poll_s > POLL_MAX or a.poll_s <= 0:
        log.write('FINAL', outcome='BAD_PARAM', detail='poll_s %r not in (0, %s]' % (a.poll_s, POLL_MAX), called=False)
        return 2
    marker = os.path.join(a.state_dir, 'called')
    if os.path.exists(marker):
        log.write('FINAL', outcome='ALREADY_CALLED', detail=open(marker).read().strip(), called=False)
        return 2
    last, last_beat = None, 0.0
    while True:
        t = time.time()
        if t >= deadline:
            log.write('FINAL', outcome='ABANDON_DEADLINE', last_conditions=last, called=False)
            return 0
        c = conditions(a)
        key = (c['c1_wf06_end'], c['c2_gpu1_free'], c['c3_readcheck_absent'])
        if last is None or key != (last['c1_wf06_end'], last['c2_gpu1_free'], last['c3_readcheck_absent']) \
                or t - last_beat >= HEARTBEAT_S:
            log.write('CONDITIONS', **c)
            last_beat = t
        last = c
        if all(key):
            got = sha256(a.launch) if os.path.isfile(a.launch) else None
            if got != a.launch_sha256:
                log.write('FINAL', outcome='LAUNCH_SHA_MISMATCH', expected=a.launch_sha256, observed=got, called=False)
                return 3
            fd = os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
            os.write(fd, ('%s %s\n' % (now_iso(), a.launch)).encode())
            os.close(fd)
            out_p = os.path.join(a.state_dir, 'launch.stdout')
            err_p = os.path.join(a.state_dir, 'launch.stderr')
            t0 = time.time()
            log.write('CALL', launch=a.launch, sha256=got, conditions=c)
            rc, note = None, ''
            with open(out_p, 'wb') as fo, open(err_p, 'wb') as fe:
                try:
                    rc = subprocess.run(['/bin/bash', a.launch], stdin=subprocess.DEVNULL, stdout=fo, stderr=fe,
                                        timeout=a.launch_timeout_s).returncode
                except subprocess.TimeoutExpired:
                    note = 'launch script exceeded %s s (own child ended by subprocess timeout)' % a.launch_timeout_s
            tail = open(out_p, 'rb').read()[-1500:].decode('utf-8', 'replace')
            log.write('FINAL', outcome='CALLED', launch_rc=rc, note=note, seconds=round(time.time() - t0, 3),
                      stdout_tail=tail, called=True)
            return 0
        time.sleep(a.poll_s)


if __name__ == '__main__':
    sys.exit(main())
