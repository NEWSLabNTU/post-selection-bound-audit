nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
cd /mnt/evo/thsxw/cl1346_pre06_b01
[ ! -e follow.py ]
cat > follow.py <<'PYF'
"""Asks the kernel for the next few shards of each label-free pass of cl1346_pre06_b01 before the pass asks for them, so that a pass, which reads one file at a time, does not stand
last in the queue of a disk that seventeen other readers share. Read only: it looks at which file each of the six passes has open, and gives posix_fadvise(WILLNEED) for the next K
names of the roster in the same folder. It opens nothing the passes do not open themselves, reads no content, writes one log line every five minutes, and ends when they have ended.
What the passes may read per second stays bounded by their own brake (the file pace).
Usage: follow.py <kept rows with the names in order> <K> <pid> [...]"""
import os
import sys
import time
from hashlib import sha256

import numpy as np

with np.load(sys.argv[1], allow_pickle=False) as z:
    names = [sha256(str(s).encode()).hexdigest()[:24] + '.npz' for s in z['ids']]
place, k, pids = {n: i for i, n in enumerate(names)}, int(sys.argv[2]), sys.argv[3:]
asked, files, size, t = {}, 0, 0, 0.
while pids:
    for p in list(pids):
        try:
            if b'cl1346_pre06_b01' not in open('/proc/%s/cmdline' % p, 'rb').read():
                raise OSError
            seen = [os.readlink('/proc/%s/fd/%s' % (p, f)) for f in os.listdir('/proc/%s/fd' % p)]
        except FileNotFoundError:
            if not os.path.exists('/proc/%s' % p):
                pids.remove(p)
            continue
        except OSError:
            pids.remove(p)
            continue
        for x in seen:
            folder, name = os.path.split(x)
            if not x.startswith('/home/') or os.path.basename(folder) != 'w' or name not in place:
                continue
            i = place[name]
            for j in range(max(i + 1, asked.get(folder, -1) + 1 if i <= asked.get(folder, -1) <= i + k else i + 1), min(i + 1 + k, len(names))):
                try:
                    fd = os.open(os.path.join(folder, names[j]), os.O_RDONLY)
                    n = os.fstat(fd).st_size
                    for at in range(0, n, 131072):       # the kernel takes no more than one readahead window per call
                        os.posix_fadvise(fd, at, 131072, os.POSIX_FADV_WILLNEED)
                    os.close(fd)
                    files, size = files + 1, size + n
                except OSError as e:
                    print(time.strftime('%F %T'), 'not asked for', names[j], e.errno, flush=True)
                asked[folder] = j
    if time.time() - t > 300:
        t = time.time()
        print(time.strftime('%F %T'), 'passes', len(pids), '| asked for', files, 'files, %.1f GB' % (size / 1e9), '| places', {f.split('/')[-3][-24:] + '/' + f.split('/')[-2]: j for f, j in asked.items()}, flush=True)
    time.sleep(.05)
print(time.strftime('%F %T'), 'all passes ended', files, 'files, %.1f GB' % (size / 1e9))
PYF
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
tmux -L cl1346b03 -f /dev/null new-session -d -s follow "taskset -c 9,10,12,13,14,19,20,23 nice -n 19 ionice -c 2 -n 4 $P -B -s follow.py ../cl1346_pre06_a01/KEPT_06.npz 4 601878 601880 601887 601888 601890 601891 2>&1 | tee follow.txt"
io() { awk '/^rchar/{print $2}' /proc/601878/io; }
sleep 3; a=$(io); sleep 30; b=$(io); echo "one pass reads $(( (b-a)/30000 )) KB/s, $((b/1000000)) MB so far"; cat follow.txt; date "+%F %T"
