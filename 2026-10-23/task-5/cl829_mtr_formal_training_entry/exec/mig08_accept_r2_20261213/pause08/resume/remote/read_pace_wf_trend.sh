nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, small: is Wayformer WOMD seed 08 still getting faster after MTR seed 08 ended, and is the disk what it waits for?
date -Is
/usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, time
t = json.load(open('/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001/terminal.json'))
end, now = datetime.datetime.fromisoformat(t['time']).timestamp(), time.time()
p, = glob.glob('/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl')
with open(p, 'rb') as f:
    f.seek(0, 2)
    f.seek(max(0, f.tell() - 6000000))
    lines = f.read().split(b'\n')[1:-1]
shift = now - time.perf_counter()
rows = [dict(json.loads(x)) for x in lines]
def line(name, lo, hi):
    e = [r for r in rows if lo <= r['end_s'] + shift < hi]
    if len(e) > 2:
        m = lambda k: sum(r[k] for r in e) / len(e)
        print('WF %s: batches %d, seconds per batch %.2f (step %.2f, waiting for data %.2f)' % (name, len(e), (e[-1]['end_s'] - e[0]['end_s']) / (len(e) - 1), m('batch_s'), m('before_batch_s')))
line('12:30-15:30, before MTR 08', datetime.datetime(2026, 12, 13, 12, 30).timestamp(), datetime.datetime(2026, 12, 13, 15, 30).timestamp())
line('10-0 min before the end', end - 600, end)
k = 0
while end + 300 * k < now:
    line('%d-%d min after' % (5 * k, 5 * k + 5), end + 300 * k, end + 300 * (k + 1))
    k += 1
def disks():
    return {x.split()[2]: [int(v) for v in x.split()[3:]] for x in open('/proc/diskstats')}
import os
d = os.stat('/tmp3').st_dev
name = os.path.basename(os.path.realpath('/sys/dev/block/%d:%d' % (os.major(d), os.minor(d))))
a, t0 = disks()[name], time.time()
time.sleep(20)
b, dt = disks()[name], time.time() - t0
print('disk %s over %.0f s: read %.1f MB/s, %.0f reads/s, written %.1f MB/s, busy %.0f %%' % (name, dt, (b[2] - a[2]) * 512 / dt / 1e6, (b[0] - a[0]) / dt, (b[6] - a[6]) * 512 / dt / 1e6, (b[9] - a[9]) / dt / 10))
m = {x.split(':')[0]: int(x.split()[1]) / 1048576 for x in open('/proc/meminfo')}
print('memory GiB: total %.0f available %.0f cached %.0f' % (m['MemTotal'], m['MemAvailable'], m['Cached']))
PY
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
ps -eo user:16,pid,pcpu,stat,comm --sort=-pcpu | head -12
date -Is
echo READ_DONE
