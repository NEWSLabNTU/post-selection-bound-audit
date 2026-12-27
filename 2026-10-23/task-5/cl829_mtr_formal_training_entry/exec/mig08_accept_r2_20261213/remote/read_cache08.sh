nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
/usr/bin/python3 -I -S -B - <<'PYEOF'
"""Is the seed-08 training data entering the page cache or being pushed out?  fincore on the 20 named files (reads no data), memory, disk share.
usage (142): python3 -I -S -B - < cache_trend.py"""
import json
import os
import subprocess
import time

CFG = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
files = [r['h5_dir'] + '/0.h5' for r in json.load(open(CFG))['fields']['train_roots']['value']]
r = subprocess.run(['fincore', '-b', '-n', '-r', '-o', 'res,size'] + files, capture_output=True, text=True)
v = [[int(y) for y in x.split()] for x in r.stdout.splitlines()]
m = {x.split(':')[0]: int(x.split()[1]) * 1024 for x in open('/proc/meminfo') if x.split(':')[0] in ('MemFree', 'Cached', 'Active(file)', 'Inactive(file)')}
now = time.strftime('%H:%M:%S')
print('CACHE', now, 'mtr08_cached', sum(x[0] for x in v), 'of', sum(x[1] for x in v), 'share %.4f' % (sum(x[0] for x in v) / sum(x[1] for x in v)), json.dumps(m, sort_keys=True))
print('per file share', [round(x[0] / x[1], 2) for x in v])


def io(tag):
    n = 0
    for p in subprocess.run(['pgrep', '-f', tag], capture_output=True, text=True).stdout.split():
        try:
            n += int([x for x in open('/proc/%s/io' % p) if x.startswith('read_bytes')][0].split()[1])
        except (OSError, IndexError):
            pass
    return n


T = {'mtr08': 'cl829-mtr-nuplan-s20261008/MTR_NUPLAN', 'wf08': 'womd-s20261008-v1-application-corrected'}
a, t = {k: io(x) for k, x in T.items()}, time.time()
time.sleep(40)
dt = time.time() - t
print('READ MB/s from disk', {k: round((io(x) - a[k]) / dt / 1e6, 2) for k, x in T.items()})
PYEOF
