nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'; uptime; free -g | sed -n 2p; df -BG --output=avail,target /home /mnt/evo
echo "== disk, MB read and written in 10 s, and the scheduler"
findmnt -no SOURCE,TARGET /home; findmnt -no SOURCE,TARGET /mnt/evo; grep -H . /sys/block/*/queue/scheduler | grep -v loop
D1=$(awk '$3 ~ /^(nvme[0-9]n[0-9]|sd[a-z])$/ {print $3,$6,$10,$13}' /proc/diskstats)
sleep 10
awk '$3 ~ /^(nvme[0-9]n[0-9]|sd[a-z])$/ {print $3,$6,$10,$13}' /proc/diskstats | paste <(echo "$D1") - | awk '{printf "%s read %.0f MB/s write %.0f MB/s busy %.0f%%\n",$1,($6-$2)*512/1e7,($7-$3)*512/1e7,($8-$4)/100}'
echo "== who works"; ps -eo user:12,pid,psr,pcpu,ni,etimes,rss,args --sort=-pcpu | head -16 | cut -c1-210
echo "== tmux of this account"; for s in /tmp/tmux-$(id -u)/*; do echo "$(basename $s): $(tmux -S $s ls 2>/dev/null | cut -c1-60 | tr '\n' ';')"; done | head -30
B=/home/thsxw/cl1344_stops_a01; cd $B
echo "== the label-free passes of the chain"
for s in 6 7 8; do /usr/bin/python3 -c "import json;x=json.load(open('chain/root/admin/PRELABEL_2026100$s.json'));print(x['seed'],{k:x[k] for k in ('files','bytes','read_seconds','seconds','peak_mb')})"; done
echo "== bands of the made-up truth grow_2, per seed (made up, no label)"
cat > /dev/null <<'NOTHING'
NOTHING
taskset -c 9 nice -n 19 env OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - <<'PY'
import json, sys
from pathlib import Path
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/thsxw/cl1344_stops_a01/code')
import common41 as c
from fit29 import joint
def rec(p):
    b = Path(p).read_bytes(); i = b.index(b'\n') + 1; h = json.loads(b[:i]); out = {}
    for k, s in h['arrays']:
        n = int(np.prod(s)); out[k] = np.frombuffer(b, '<f8', n, i).reshape(s); i += 8 * n
    return h, out
M = None
for s in (20261006, 20261007, 20261008):
    f = Path('/home/thsxw/cl1344_stops_a01/chain/root/records_%d/stage_01' % s)
    h, a = rec(f / 'F_product'); _, x = rec(f / 'F_acted')
    M = c.registered(len(a['W4'])) if M is None else M
    print(s, 'windows', len(a['W4']), 'mean error of S0 %.1f mm' % a['errors'].mean(), {k: ['%.3f' % v for v in joint.band(a[k], M)] for k in ('W4', 'W2', 'W1', 'W3')}, 'acted N6 %d S %d of %d' % (x['N6|F0'].sum(), x['S|F0'].sum(), x['replaceable'].sum()), flush=True)
PY
date '+%F %T'
