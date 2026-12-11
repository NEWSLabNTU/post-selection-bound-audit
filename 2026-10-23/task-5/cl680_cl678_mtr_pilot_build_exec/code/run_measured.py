#!/usr/bin/env python3
"""CL680 P3 runner: run one build as a child process and record what P3 needs.

Records (server clock): start/end ISO time, wall seconds, load average and MemAvailable at start/end, a sample every
30 s (load, child niceness from /proc/<pid>/stat, child VmRSS/VmHWM, child threads), the child's rusage from wait4
(user/system CPU seconds, max RSS), product bytes and file count, exit status, and the number of build processes (1).
The process priority is set by the launcher (ionice -c2 -n7 nice -n 19); the observed values are recorded here.
If the child runs longer than --limit seconds it is terminated (own process only) and recorded as TIMEOUT.
usage: python -B run_measured.py RECORD_DIR PRODUCT_DIR LIMIT_SECONDS -- CMD...
"""
import datetime
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def loadavg():
    return open('/proc/loadavg').read().split()[:3]


def mem_available_kb():
    for line in open('/proc/meminfo'):
        if line.startswith('MemAvailable:'):
            return int(line.split()[1])


def proc_sample(pid):
    s = {}
    try:
        stat = open('/proc/%d/stat' % pid).read()
        fields = stat[stat.rindex(')') + 2:].split()
        s['nice'] = int(fields[16])
        s['threads'] = int(fields[17])
        for line in open('/proc/%d/status' % pid):
            if line.startswith(('VmRSS:', 'VmHWM:')):
                s[line.split(':')[0]] = int(line.split()[1])
    except (FileNotFoundError, ProcessLookupError, ValueError):
        pass
    return s


def tree_size(path):
    total, files = 0, 0
    for d, _, names in os.walk(path):
        for n in names:
            total += os.path.getsize(os.path.join(d, n))
            files += 1
    return total, files


def main(argv):
    rec, product, limit = Path(argv[1]), Path(argv[2]), int(argv[3])
    cmd = argv[argv.index('--') + 1:]
    rec.mkdir()
    r = {'schema': 'cl680-p3-record-v1', 'cmd': cmd, 'limit_seconds': limit, 'build_processes': 1,
         'runner_pid': os.getpid(), 'runner_nice': os.nice(0),
         'ionice_runner': subprocess.run(['ionice', '-p', str(os.getpid())], capture_output=True, text=True).stdout.strip(),
         'env_threads': {k: os.environ.get(k) for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS')},
         'start': now(), 'loadavg_start': loadavg(), 'mem_available_kb_start': mem_available_kb()}
    t0 = time.monotonic()
    out = open(rec / 'child_stdout.txt', 'xb')
    child = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    r['child_pid'] = child.pid
    samples = open(rec / 'samples.jsonl', 'x', encoding='utf-8')
    status, rusage, timed_out, last = None, None, False, -1e9
    while True:
        pid, st, ru = os.wait4(child.pid, os.WNOHANG)
        if pid == child.pid:
            status, rusage = st, ru
            break
        el = time.monotonic() - t0
        if el - last >= 30:
            last = el
            samples.write(json.dumps({'t': now(), 'elapsed': round(el, 1), 'loadavg': loadavg(),
                                      'mem_available_kb': mem_available_kb(), **proc_sample(child.pid)}) + '\n')
            samples.flush()
        if el > limit and not timed_out:
            timed_out = True
            child.send_signal(signal.SIGTERM)
        time.sleep(2)
    samples.close()
    out.close()
    r.update(end=now(), wall_seconds=round(time.monotonic() - t0, 1), loadavg_end=loadavg(),
             mem_available_kb_end=mem_available_kb(), timed_out=timed_out,
             exit_code=os.waitstatus_to_exitcode(status),
             cpu_user_seconds=round(rusage.ru_utime, 2), cpu_system_seconds=round(rusage.ru_stime, 2),
             max_rss_kb=rusage.ru_maxrss)
    r['product_bytes'], r['product_files'] = tree_size(product)
    with open(rec / 'measure.json', 'x', encoding='utf-8') as f:
        json.dump(r, f, indent=1, sort_keys=True)
    print(json.dumps(r, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
