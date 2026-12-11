"""CL436 supplement 11, T2: three seed processes and the joint on one cohort, resident memory sampled every 20 ms.
Judges nothing; after a non-zero return code it starts no further step.

  python -B m_run.py NAME     reads T/cohorts/NAME/config.json; writes T/runs/NAME (new)
"""
import array
import json
import os
import resource
import subprocess
import sys
import time

import expect11 as E
import lib11

D, T, TS = (os.environ[k] for k in ('S11_D', 'S11_T', 'S11_TS'))
name = sys.argv[1]
cfg = os.path.join(T, 'cohorts', name, 'config.json')
rdir = os.path.join(T, 'runs', name)
os.makedirs(rdir)
run = os.path.join(rdir, 'run')
record = {'address_space_limit': E.AS_LIMIT, 'sampling_seconds': 0.02, 'steps': {}}


def cap():
    resource.setrlimit(resource.RLIMIT_AS, (E.AS_LIMIT, E.AS_LIMIT))


for step in ('20261006', '20261007', '20261008', 'joint'):
    marks = os.path.join(rdir, 'marks_%s.jsonl' % step)
    argv = [sys.executable, '-B', os.path.join(TS, 'm_timed.py'), '--marks', marks, '--', '--config', cfg, '--mode',
            'standin', '--root', run] + (['joint'] if step == 'joint' else ['seed', step])
    times, rss = array.array('d'), array.array('d')
    t0 = time.time()
    with open(os.path.join(rdir, 'stdout_%s.txt' % step), 'xb') as so, open(os.path.join(rdir, 'stderr_%s.txt' % step),
                                                                            'xb') as se:
        p = subprocess.Popen(argv, cwd=D, stdout=so, stderr=se, stdin=subprocess.DEVNULL, preexec_fn=cap)
        while True:
            pid, status, usage = os.wait4(p.pid, os.WNOHANG)
            if pid:
                break
            try:
                with open('/proc/%d/status' % p.pid, encoding='ascii', errors='replace') as f:
                    for line in f:
                        if line.startswith('VmRSS:'):
                            times.append(time.time())
                            rss.append(int(line.split()[1]) * 1024)
                            break
            except OSError:
                pass
            time.sleep(0.02)
    p.returncode = os.waitstatus_to_exitcode(status)
    one = {'rc': p.returncode, 'seconds': time.time() - t0, 'maxrss': usage.ru_maxrss * 1024, 'samples': len(times),
           'sampled_peak': int(max(rss)) if len(rss) else None, 'user_seconds': usage.ru_utime,
           'system_seconds': usage.ru_stime}
    try:
        with open(marks, encoding='utf-8') as f:
            one['phases'] = lib11.phases([json.loads(x) for x in f if x.strip()], times, rss)
    except (OSError, ValueError, KeyError) as e:
        one['phases'], one['phases_error'] = {}, type(e).__name__
    record['steps'][step] = one
    print(json.dumps({step: one}, sort_keys=True), flush=True)
    if p.returncode != 0:
        break
with open(os.path.join(rdir, 'RUN.json'), 'x', encoding='utf-8') as f:
    json.dump(record, f, indent=1, sort_keys=True)
