nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Trial: read ONE file ahead of the resumed seed-08 training (attempt a0002).  ONLY when the conditions of CL1102 hold in epoch 2 and it is released.
# supersedes remote/start_ahead08.sh (never sent: one word the SSH wrapper refuses; it named attempt a0001).  The program below is unchanged.
set -eu
D=/tmp3/thsxw_mtr_formal/mtr08_chain_r2
date -Is
test ! -e $D/ahead08.py
test ! -e $D/ahead_01
J=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0002
T=$(ls /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0002/runs/*/timing_rank0.jsonl)
test ! -e $J/terminal.json
N=$(/usr/bin/python3 -I -S -c 'import json,sys; print(json.load(open(sys.argv[1]))["pid"])' $J/training.json)
tr '\0' ' ' < /proc/$N/cmdline | grep -c 'RESUME_A0002.json'
cat > $D/ahead08.py <<'PYEOF'
"""Read ahead one file: while the seed-08 training walks file k, read file k+1 front to back and throw the bytes away, so it is in the page cache in time.
supersedes tools/warm_cache08.py (b7b68de2, never run): the training walks its 20 files strictly in order (records/READ_order08_20261213_174158.txt),
and files loaded long before their turn were pushed out again, so only the next file is worth reading.
Opens the data and the batch log read-only; writes only its own log; sends no signal; touches no process, configuration or data.  Stops by itself after
--max-files files, when a file named STOP appears beside the log, or when the training process is gone.  NOT RUN without approval.
usage: python3 -I -S -B ahead08.py --log DIR --max-files N [--files F ... --timing F --starts N ... --pid P --poll S]   (bracket: local test only)"""
import argparse
import glob
import json
import os
import subprocess
import time

CFG = '/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'
TIMING = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl'
STARTS = [0, 246, 829, 1410, 1939, 2475, 3125, 3720, 4245, 4799, 5349, 5894, 6441, 6972, 7525, 8209, 8701, 9366, 9956, 10537]
PER_EPOCH, EPOCHS = 11029, 40
ap = argparse.ArgumentParser()
ap.add_argument('--log', required=True)
ap.add_argument('--max-files', type=int, required=True)
ap.add_argument('--files', nargs='*')
ap.add_argument('--timing')
ap.add_argument('--starts', nargs='*', type=int)
ap.add_argument('--pid', type=int, default=2694963)
ap.add_argument('--poll', type=float, default=15)
a = ap.parse_args()
os.mkdir(a.log)
t0 = time.time()
files = a.files or [r['h5_dir'] + '/0.h5' for r in json.load(open(CFG))['fields']['train_roots']['value']]
starts = a.starts or STARTS
timing = a.timing or glob.glob(TIMING)[0]
assert len(files) == len(starts) and starts == sorted(starts)


def log(**kw):
    with open(os.path.join(a.log, 'ahead.log'), 'a') as f:
        f.write(json.dumps(dict(kw, t=time.strftime('%Y-%m-%dT%H:%M:%S%z'), seconds=round(time.time() - t0, 1)), sort_keys=True) + '\n')


def share(f):
    if a.files:
        return 0.0
    r = subprocess.run(['fincore', '-b', '-n', '-r', '-o', 'res', f], capture_output=True, text=True, check=True)
    return int(r.stdout) / os.stat(f).st_size


def place():
    """(epoch, batch, file index) of the last complete line of the batch log, or None before the first one."""
    with open(timing, 'rb') as h:
        h.seek(max(0, os.fstat(h.fileno()).st_size - 8192))
        rows = h.read().split(b'\n')[:-1]
    if not rows:
        return None
    r = json.loads(rows[-1])
    b = r['batch_idx'] % PER_EPOCH
    return r['epoch'], b, max(i for i, s in enumerate(starts) if s <= b)


def stop():
    if os.path.exists(os.path.join(a.log, 'STOP')):
        return 'STOP_FILE'
    if not os.path.exists('/proc/%d' % a.pid):
        return 'TRAINING_GONE'
    return None


log(event='START', files=len(files), timing=timing, max_files=a.max_files, pid=a.pid)
done, count, why = None, 0, None
while why is None:
    why = stop()
    p = None if why else place()
    if p is None:
        time.sleep(0 if why else a.poll)
        continue
    epoch, batch, k = p
    if epoch >= EPOCHS and k == len(files) - 1:
        why = 'LAST_FILE'
        break
    if done == (epoch, k):
        time.sleep(a.poll)
        continue
    f, t, n = files[(k + 1) % len(files)], time.time(), 0
    before = share(f)
    if before < 0.99:
        with open(f, 'rb', buffering=0) as h:
            while True:
                why = stop() if n % (1 << 28) == 0 else None
                b = b'' if why else h.read(1 << 23)
                if not b:
                    break
                n += len(b)
    q = place()
    log(event='FILE', file=(k + 1) % len(files) + 1, epoch=epoch, batch_at_start=batch, batch_at_end=q[1], read=n, share_before=round(before, 4),
        share_after=round(share(f), 4), mb_s=round(n / 1e6 / max(time.time() - t, 1e-6), 1))
    done, count = (epoch, k), count + 1
    if why is None and count >= a.max_files:
        why = 'MAX_FILES'
log(event='END', why=why, files_read=count)
PYEOF
echo "52b1641706d6a7b71a457c2e4d27caf4f32f5b00db5713d94a66e86483852940  $D/ahead08.py" | sha256sum -c -
setsid nohup /usr/bin/python3 -I -S -B $D/ahead08.py --log $D/ahead_01 --max-files 1 --pid $N --timing $T > $D/ahead_01.out 2> $D/ahead_01.err < /dev/null &
sleep 30
cat $D/ahead_01/ahead.log $D/ahead_01.err
pgrep -af ahead08.py || true
date -Is
echo AHEAD_STARTED
