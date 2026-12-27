# reads rehearsal 03's two sets of results; then writes 256 files of 4 MB below /home/thsxw/wf_p7_cl1020/disk_test_cl1162_01 (they stay) and reads them back from the disk
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+NOW %F %T %z'
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import collections, hashlib, json, os, time
from pathlib import Path
T = Path('/home/thsxw/wf_p7_cl1020')
R = T / 'rehearsal_cl1162_03'
A, B = R / 'run/real_released_place/p7/sets', R / 'elsewhere/real_elsewhere/sets'
for d in sorted(p for p in A.iterdir() if p.name.startswith('s08_')):
    print(d.name, dict(collections.Counter(f.name if f.name.isupper() or f.name[0].isupper() else '*' + f.suffix for f in d.rglob('*') if f.is_file())))
def flat(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, at + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, at + '/[]')
    else:
        yield at, x
keys = collections.defaultdict(set)
for f in sorted(A.glob('s08_*/**/*.json')):
    a, b = f.read_bytes(), (B / f.relative_to(A)).read_bytes()
    if a != b:
        x, y = list(flat(json.loads(a))), list(flat(json.loads(b)))
        if [k for k, _ in x] != [k for k, _ in y]:
            print('OTHER STRUCTURE', f.relative_to(A))
        for (k, u), (_, v) in zip(x, y):
            if u != v:
                keys[f.name].add((k, str(u)[:60], str(v)[:60]) if not any(k == q[0] for q in keys[f.name]) else ('', '', ''))
for n, q in keys.items():
    print('DIFFERS IN', n)
    for t in sorted(q):
        if t[0]:
            print('   ', t)
D = T / 'disk_test_cl1162_01'
D.mkdir()
data, times = os.urandom(4 * 10 ** 6), []
for i in range(256):
    t = time.perf_counter()
    with (D / ('%03d.bin' % i)).open('xb') as h:
        h.write(data); h.flush(); os.fsync(h.fileno())
    times.append(time.perf_counter() - t)
times.sort()
print('WRITE+FSYNC 4 MB: median %.1f ms, 95%% %.1f ms, max %.1f ms, total %.1f s' % (times[128] * 1e3, times[243] * 1e3, times[-1] * 1e3, sum(times)))
for p in D.iterdir():
    fd = os.open(str(p), os.O_RDONLY); os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED); os.close(fd)
t = time.perf_counter()
n = sum(len((D / ('%03d.bin' % i)).read_bytes()) for i in range(256))
s = time.perf_counter() - t
print('READ BACK %d bytes in %.2f s = %.0f MB/s' % (n, s, n / s / 1e6))
PY
date '+NOW %F %T %z'; echo READ_OK
