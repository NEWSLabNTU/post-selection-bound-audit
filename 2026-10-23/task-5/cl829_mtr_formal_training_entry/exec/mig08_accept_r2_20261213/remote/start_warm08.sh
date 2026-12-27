nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# One reading pass of the seed-08 training files into the page cache.  ONLY after the owner's or the coordinator's yes.
set -eu
D=/tmp3/thsxw_mtr_formal/mtr08_chain_r2
date -Is
test ! -e $D/warm_cache08.py
test ! -e $D/warm_01
kill -0 2694963
cat > $D/warm_cache08.py <<'PYEOF'
"""One pass: read the seed-08 training files that are not fully in the page cache, front to back, one file at a time, and throw the bytes away.
Opens the files read-only; writes only its own log; sends no signal; touches no process, configuration or data.  Stops by itself after --limit
seconds, when a file named STOP appears beside the log, or when the training process is gone.  NOT RUN without approval.
usage: python3 -I -S -B warm_cache08.py --log DIR [--limit 3600] [--files F ... --pid 0]   (--files/--pid: local test only)"""
import argparse
import json
import os
import subprocess
import time

CFG = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
ap = argparse.ArgumentParser()
ap.add_argument('--log', required=True)
ap.add_argument('--limit', type=float, default=3600)
ap.add_argument('--files', nargs='*')
ap.add_argument('--pid', type=int, default=2694963)
a = ap.parse_args()
os.mkdir(a.log)
t0 = time.time()


def log(**kw):
    with open(os.path.join(a.log, 'warm.log'), 'a') as f:
        f.write(json.dumps(dict(kw, t=time.strftime('%Y-%m-%dT%H:%M:%S%z'), seconds=round(time.time() - t0, 1)), sort_keys=True) + '\n')


def cached(files):
    if a.files:
        return [0] * len(files)
    r = subprocess.run(['fincore', '-b', '-n', '-r', '-o', 'res'] + files, capture_output=True, text=True, check=True)
    return [int(x) for x in r.stdout.split()]


files = a.files or [r['h5_dir'] + '/0.h5' for r in json.load(open(CFG))['fields']['train_roots']['value']]
size = [os.stat(f).st_size for f in files]
before = cached(files)
todo = [f for f, s, c in zip(files, size, before) if c < 0.99 * s]
log(event='START', files=len(files), to_read=len(todo), bytes=sum(size), cached=sum(before), limit=a.limit)
why, done = 'ALL_READ', 0


def stop():
    if os.path.exists(os.path.join(a.log, 'STOP')):
        return 'STOP_FILE'
    if time.time() - t0 > a.limit:
        return 'TIME_LIMIT'
    if a.pid and not os.path.exists('/proc/%d' % a.pid):
        return 'TRAINING_GONE'
    return None


for f in todo:
    t, n = time.time(), 0
    with open(f, 'rb', buffering=0) as h:
        while True:
            w = stop() if n % (1 << 28) == 0 else None
            b = b'' if w else h.read(1 << 23)
            if not b:
                break
            n += len(b)
    done += n
    log(event='FILE', file=f, read=n, mb_s=round(n / 1e6 / max(time.time() - t, 1e-6), 1))
    if w:
        why = w
        break
after = cached(files)
log(event='END', why=why, read=done, cached=sum(after), share=round(sum(after) / sum(size), 4))
PYEOF
echo "b7b68de24b081c009b255c370a3c258f718a7ac084966398187746ca01c3276d  $D/warm_cache08.py" | sha256sum -c -
setsid nohup /usr/bin/python3 -I -S -B $D/warm_cache08.py --log $D/warm_01 --limit 3600 > $D/warm_01.out 2> $D/warm_01.err < /dev/null &
sleep 30
cat $D/warm_01/warm.log $D/warm_01.err
pgrep -af warm_cache08.py
date -Is
echo WARM_STARTED
