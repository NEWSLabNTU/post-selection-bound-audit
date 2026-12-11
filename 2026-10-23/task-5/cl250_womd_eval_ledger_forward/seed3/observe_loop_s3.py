"""CL250 supplement 04: local observation loop for phase_b_s3 after deployment (main dispatch section 2: read-only,
at least 20 minutes apart). Runs ssh/p04_observe_s3.sh through the CL250 ssh_log wrapper and logs each reading to
records/OBSERVE_LOG_seed3.jsonl. Exit codes: 0 DONE_phase_b_s3 seen; 20 a STOP_phase_b_s3 seen; 21 controller gone
with neither marker; 22 time cap (10 h) reached. Leaves nothing on 241.
"""
import datetime, json, os, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = HERE.parent / 'phase_b' / 'ssh_log.py'
SCRIPT = HERE / 'ssh' / 'p04_observe_s3.sh'
LOG = HERE / 'records' / 'OBSERVE_LOG_seed3.jsonl'
INTERVAL = 20 * 60
CAP = 10 * 3600
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def log(rec):
    rec = dict(local_time=now(), **rec)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(json.dumps(rec, ensure_ascii=False), flush=True)


def observe():
    try:
        p = subprocess.run([sys.executable, str(SSH_LOG), '10.4.42.241', '--script', str(SCRIPT), '--timeout', '300'],
                           capture_output=True, timeout=600, env=ENV, stdin=subprocess.DEVNULL)
    except Exception as exc:
        return {'ok': False, 'tail': 'local %s: %s' % (type(exc).__name__, exc)}
    out = p.stdout.decode('utf-8', 'replace').replace('\r', '')
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    j = re.search(r'^CL250_S3_OBSERVATION (.*)$', out, re.M)
    rec = {'ssh_log_n': int(m.group(1)) if m else None, 'rc': m.group(2) if m else None}
    if not j or not m or m.group(2) != '0':
        rec.update(ok=False, tail=(out + p.stderr.decode('utf-8', 'replace'))[-400:])
        return rec
    try:
        rec.update(ok=True, observation=json.loads(j.group(1)))
    except ValueError as exc:
        rec.update(ok=False, tail='unparseable observation: %s' % exc)
    return rec


def main():
    t0 = time.time()
    log({'event': 'observe_start', 'interval_s': INTERVAL, 'pid': os.getpid()})
    fails = 0
    while True:
        time.sleep(INTERVAL)
        r = observe()
        r['event'] = 'observe'
        log(r)
        if r.get('ok'):
            fails = 0
            s = r['observation']['summaries']
            if 'STOP_phase_b_s3' in s:
                log({'event': 'end_stop'})
                sys.exit(20)
            if 'DONE_phase_b_s3' in s:
                log({'event': 'end_done'})
                sys.exit(0)
            if not r['observation']['controller']['active']:
                log({'event': 'end_controller_gone'})
                sys.exit(21)
        else:
            fails += 1
            if fails >= 3:
                try:
                    q = subprocess.run(['rasdial', 'NEWSLAB442'], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
                    log({'event': 'rasdial', 'rc': q.returncode, 'out': q.stdout.decode('gbk', 'replace')[-200:]})
                except Exception as exc:
                    log({'event': 'rasdial', 'error': '%s: %s' % (type(exc).__name__, exc)})
                fails = -1000   # main dispatch section 2: reconnect attempt only once
        if time.time() - t0 + INTERVAL > CAP:
            log({'event': 'end_cap'})
            sys.exit(22)


if __name__ == '__main__':
    main()
