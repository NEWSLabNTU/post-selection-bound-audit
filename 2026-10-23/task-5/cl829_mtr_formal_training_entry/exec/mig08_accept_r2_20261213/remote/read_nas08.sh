nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
date -Is
echo "== local disks"; df -h -x tmpfs -x devtmpfs -x overlay -x squashfs | grep -v "^/dev/loop"; lsblk -d -o NAME,ROTA,SIZE,MODEL | grep -v loop
cd /home/thsxw && timeout 280 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PYEOF'
"""How fast can 142 read MTR training records from the lab drive (sshfs)?  Reads existing WOMD training files only (mtr_womd_lzf_v1, native MTR groups, same
reader as the nuPlan files); writes nothing anywhere; starts and ends only its own 8 reader processes.
usage (142): /home/thsxw/cl464/venv310/bin/python -I -B - < nas_read08.py"""
import glob
import multiprocessing as mp
import os
import random
import time

import h5py

ROOT = '/home/thsxw/labdrive_home/mtr_womd_lzf_v1'


def disk():
    for x in open('/proc/diskstats'):
        p = x.split()
        if p[2] == 'sdc':
            return int(p[12])


def net():
    for x in open('/proc/net/dev'):
        if x.strip().startswith('eno1:'):
            return int(x.split(':')[1].split()[0])


def worker(path, seed, seconds, q):
    rng = random.Random(seed)
    with h5py.File(path, 'r') as f:
        keys = list(f.keys())
        rng.shuffle(keys)
        n = raw = stored = 0
        t = time.time()
        for k in keys:
            g = f[k]
            for name in g:
                d = g[name]
                d[()]
                raw += d.size * d.dtype.itemsize
                stored += d.id.get_storage_size()
            n += 1
            if time.time() - t > seconds:
                break
        q.put((n, raw, stored, time.time() - t, len(keys)))


def run(label, paths, seconds):
    q, t, b, d = mp.Queue(), time.time(), net(), disk()
    ps = [mp.Process(target=worker, args=(paths[i % len(paths)], 100 + i, seconds, q)) for i in range(8)]
    for p in ps:
        p.start()
    r = [q.get(timeout=seconds + 120) for _ in ps]
    for p in ps:
        p.join()
    dt = max(x[3] for x in r)
    n = sum(x[0] for x in r)
    print('%s: files %d, %d records in %.1f s = %.1f records/s; stored %.3f MB/record, %.1f MB/s stored; eno1 %.1f MB/s; /tmp3 disk busy %.2f; start-up %.1f s' % (
        label, len(set(paths)), n, dt, n / dt, sum(x[2] for x in r) / n / 1e6, sum(x[2] for x in r) / dt / 1e6,
        (net() - b) / (time.time() - t) / 1e6, (disk() - d) / 1000 / (time.time() - t), time.time() - t - dt), flush=True)


if __name__ == '__main__':
    files = sorted(glob.glob(ROOT + '/training-*/0.h5'))
    size = {f: os.stat(f).st_size for f in files}
    print('files', len(files), 'GB %.1f' % (sum(size.values()) / 1e9), 'first three', [(f.split('/')[-2], size[f]) for f in files[:3]], flush=True)
    for f in files[-2:]:
        t, n, b = time.time(), 0, net()
        with open(f, 'rb', buffering=0) as h:
            while n < 1 << 30:
                x = h.read(1 << 22)
                if not x:
                    break
                n += len(x)
        dt = time.time() - t
        print('sequential %s: %.2f GB in %.1f s = %.1f MB/s; eno1 %.1f MB/s' % (f.split('/')[-2], n / 1e9, dt, n / 1e6 / dt, (net() - b) / 1e6 / dt), flush=True)
    run('random, 8 readers in one file (as training does)', [files[0]], 45)
    run('random, 8 readers in eight files', files[1:9], 45)
PYEOF
echo rc $?; pgrep -fc nas_read08 || true; date -Is
