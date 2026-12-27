# does reading in the idle class of the disk scheduler (mq-deadline) leave S5 alone? 12 s without, 12 s with, five times. Reads ledgers of my own, writes nothing
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime
/usr/bin/python3 -I -B - <<'END'
import os, subprocess, time
from pathlib import Path
S = ('2099191', '2099192', '2099193')
L = Path('/home/thsxw/cl1341_mtr_ledgers_from139_20261223')
files = [str(p) for d in sorted(L.iterdir()) if d.name in ('07_F', '08_F', '08_C') or d.name.endswith('_F') for p in d.rglob('*') if p.is_file() and p.stat().st_size > 5e6][-3000:]
print('files to read from', len(files))
def look():
    r = []
    for p in S:
        ran, ready = map(int, open('/proc/%s/schedstat' % p).read().split()[:2])
        r.append((ran + ready) / 1e9)
    d = [x.split() for x in open('/proc/diskstats')]
    return time.time(), r, next(int(x[5]) * 512 / 1e6 for x in d if x[2] == 'sdb')
sums = {0: [], 1: []}
k = 0
for i in range(10):
    on, p = i % 2, None
    if on:
        part = '\n'.join(files[k * 600:(k + 1) * 600]); k += 1
        p = subprocess.Popen(['taskset', '-c', '12', 'ionice', '-c', '3', 'nice', '-n', '19', 'timeout', '12', 'xargs', '-d', '\n', '-I{}', 'dd', 'if={}', 'of=/dev/null', 'bs=256k', 'iflag=direct', 'status=none'], stdin=subprocess.PIPE, text=True, stderr=subprocess.DEVNULL)
        p.stdin.write(part); p.stdin.close()
    t, a, d = look(); time.sleep(11.5); u, b, e = look()
    share = [100 * (y - x) / (u - t) for x, y in zip(a, b)]
    sums[on].append(sum(share) / 3)
    print('reading' if on else 'without', 'S5 ran or ready %', ' '.join('%.0f' % x for x in share), '| sdb read MB/s %.0f' % ((e - d) / (u - t)), flush=True)
    if p: p.wait()
print('mean without %.1f, reading %.1f' % tuple(sum(v) / len(v) for v in (sums[0], sums[1])))
END
date '+%F %T'; tail -n 3 /home/thsxw/cl1341_first_read_b04/probe/console.txt | cut -c1-100; ls /home/thsxw/cl1341_first_read_b04/probe/FINISHED; cat /home/thsxw/mtr_womd_label_free_2/chain.txt
