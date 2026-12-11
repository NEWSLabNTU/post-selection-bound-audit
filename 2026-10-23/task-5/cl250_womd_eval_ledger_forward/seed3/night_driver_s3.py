"""CL250 supplement 04: unattended chain for seed 20261008 (phase_b_s3).

  1 wait      s3_trainend_watch.py (byte copy of wait_training_end_s3.py; renamed 10:3x so CL308's process search no longer matches it) (section 0); rc 10 abnormal end / 11 24 h -> stop here with that code
  2 preflight ssh/p03_preflight_s3.sh (read-only): supplement 03 item 1, phase_b_r3 identity file, all B0 items incl.
              checkpoint SHA against lineage, seed-3 bind dry run, disk projection. Not passing -> exit 31.
  3 GPU gate  if no card qualifies (r3 gpu_selection: >= 8 GiB free, most free), re-check with ssh/p06 every 20 min,
              at most 6 h in total (main dispatch B0 wait) -> exit 32.
  4 deploy    deploy_phase_b_s3_241.sh through ssh_log (creates phase_b_s3 and starts the controller) -> exit 33 on failure
  5 observe   observe_loop_s3.py (read-only, >= 20 min apart) -> exit 40 + (1 stop, 2 controller gone, 3 cap)
  6 collect   ssh/p05_collect_s3.sh (readback, B3, inventory) -> exit 0, or 50 on failure
Every step is logged to records/DRIVER_LOG_seed3.jsonl; raw ssh outputs go to records/driver_<step>_<n>.txt.
"""
import datetime, json, os, pathlib, re, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
SSH_LOG = HERE.parent / 'phase_b' / 'ssh_log.py'
LOG = HERE / 'records' / 'DRIVER_LOG_seed3.jsonl'
ENV = dict(os.environ, PYTHONIOENCODING='utf-8')


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def log(rec):
    rec = dict(local_time=now(), **rec)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    print(json.dumps(rec, ensure_ascii=False), flush=True)


def ssh(script, tag, marker, timeout):
    """One logged ssh_log call; returns (rc, ssh_log number, parsed marker JSON or None, raw text)."""
    try:
        p = subprocess.run([sys.executable, str(SSH_LOG), '10.4.42.241', '--script', str(script), '--timeout', str(timeout)],
                           capture_output=True, timeout=timeout + 300, env=ENV, stdin=subprocess.DEVNULL)
        out = p.stdout.decode('utf-8', 'replace').replace('\r', '') + p.stderr.decode('utf-8', 'replace')
    except Exception as exc:
        out = 'local %s: %s' % (type(exc).__name__, exc)
    m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', out)
    n = int(m.group(1)) if m else None
    (HERE / 'records' / ('driver_%s_%s.txt' % (tag, n))).write_text(out, encoding='utf-8')
    data = None
    if marker:
        j = re.search(r'^%s (.*)$' % marker, out, re.M)
        if j:
            try:
                data = json.loads(j.group(1))
            except ValueError:
                data = None
    return (m.group(2) if m else None), n, data, out


def read_only(script, tag, marker, timeout, tries=3):
    """Read-only call with retries on connection failure (one rasdial after the third failure)."""
    for attempt in range(1, tries + 2):
        rc, n, data, out = ssh(script, tag, marker, timeout)
        log({'event': tag, 'attempt': attempt, 'ssh_log_n': n, 'rc': rc, 'parsed': data is not None})
        if rc == '0' and data is not None:
            return data
        if attempt == tries:
            try:
                q = subprocess.run(['rasdial', 'NEWSLAB442'], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
                log({'event': 'rasdial', 'rc': q.returncode, 'out': q.stdout.decode('gbk', 'replace')[-200:]})
            except Exception as exc:
                log({'event': 'rasdial', 'error': '%s: %s' % (type(exc).__name__, exc)})
        time.sleep(300)
    return None


def main():
    log({'event': 'driver_start', 'pid': os.getpid()})
    rc = subprocess.run([sys.executable, '-u', str(HERE / 's3_trainend_watch.py')], env=ENV,
                        stdout=open(HERE / 'records' / 'wait_stdout_v2.txt', 'a', encoding='utf-8'),
                        stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
    log({'event': 'wait_exit', 'rc': rc})
    if rc != 0:
        sys.exit(rc if rc in (10, 11) else 19)

    pre = read_only(HERE / 'ssh' / 'p03_preflight_s3.sh', 'preflight', 'CL250_S3_PREFLIGHT', 1800)
    log({'event': 'preflight_result', 'result': pre})
    if not pre or not pre.get('pass'):
        sys.exit(31)

    gate_start, gpu = time.time(), pre.get('gpu_selection')
    while gpu is None:
        if time.time() - gate_start >= 6 * 3600:
            log({'event': 'gpu_gate_timeout'})
            sys.exit(32)
        time.sleep(1200)
        g = read_only(HERE / 'ssh' / 'p06_gpu_check_s3.sh', 'gpu_check', 'CL250_S3_GPU', 300) or {}
        gpu = g.get('gpu_selection')
    log({'event': 'gpu_gate_passed', 'waited_s': round(time.time() - gate_start), 'gpu': gpu})

    rc, n, _, out = ssh(HERE.parent / 'deploy_phase_b_s3_241.sh', 'deploy', None, 600)
    pid = re.search(r'CL250 phase_b_s3 pid=(\d+) time=(\S+)', out)
    log({'event': 'deploy', 'ssh_log_n': n, 'rc': rc, 'controller_pid': pid.group(1) if pid else None,
         'remote_time': pid.group(2) if pid else None})
    if rc != '0' or not pid:
        sys.exit(33)

    rc = subprocess.run([sys.executable, '-u', str(HERE / 'observe_loop_s3.py')], env=ENV,
                        stdout=open(HERE / 'records' / 'observe_stdout.txt', 'a', encoding='utf-8'),
                        stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
    log({'event': 'observe_exit', 'rc': rc})
    if rc != 0:
        sys.exit({20: 41, 21: 42, 22: 43}.get(rc, 44))

    result = read_only(HERE / 'ssh' / 'p05_collect_s3.sh', 'collect', 'CL250_PHASE_B_S3_VERIFIED', 3600, tries=2)
    log({'event': 'collect_result', 'ok': result is not None})
    sys.exit(0 if result is not None else 50)


if __name__ == '__main__':
    main()
