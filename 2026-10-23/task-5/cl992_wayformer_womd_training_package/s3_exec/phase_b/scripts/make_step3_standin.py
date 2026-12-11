"""PC stand-in tree for step3_baseline_read_142.sh (own tooling, not a check of a registered property).
usage: python -I -B make_step3_standin.py OUT_DIR VARIANT   (VARIANT: done | running | missing)
Builds OUT/W/code/s3_throttle_r3.py (copy of the local r3 throttle), OUT/C/s0{7,8}_gates_r1/launch/... with the shard
pid.txt/exit.txt mtimes set to the real CL807 times as stated in the CL462 relay (07 shards 20:20:51 .. 02:00, 08 shards
23:28:10 .. 05:02, 2026-12-06/07 +0800), and OUT/R/timing_rank0.jsonl: 0.82 s steps on this PC's monotonic clock, ending
now and reaching back 30 h, with an epoch boundary every 20000 rows.  done: all 16 exits; running: 08 k7 without exit.txt;
missing: 08 k7 without pid.txt."""
import json, os, shutil, sys, time
from datetime import datetime

out, variant = sys.argv[1], sys.argv[2]
assert variant in ('done', 'running', 'missing')
here = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(out):
    raise SystemExit('refuse: %s exists' % out)
os.makedirs(os.path.join(out, 'W', 'code'))
shutil.copyfile(os.path.join(here, 's3_throttle_r3.py'), os.path.join(out, 'W', 'code', 's3_throttle_r3.py'))
os.makedirs(os.path.join(out, 'proc'))


def ep(s):
    return datetime.fromisoformat(s).timestamp()


starts = {'s07': ['2026-12-06T20:20:51+08:00'] + ['2026-12-06T20:41:%02d+08:00' % (10 + k) for k in range(7)],
          's08': ['2026-12-06T23:28:10+08:00'] + ['2026-12-06T23:49:%02d+08:00' % (10 + k) for k in range(7)]}
ends = {'s07': ['2026-12-07T01:5%d:00+08:00' % k for k in range(7)] + ['2026-12-07T02:00:00+08:00'],
        's08': ['2026-12-07T04:5%d:00+08:00' % k for k in range(7)] + ['2026-12-07T05:02:00+08:00']}
for s in ('s07', 's08'):
    g = os.path.join(out, 'C', s + '_gates_r1', 'launch')
    for k in range(8):
        d = os.path.join(g, 'shard_k%d_of_8' % k)
        os.makedirs(d)
        if not (variant == 'missing' and s == 's08' and k == 7):
            p = os.path.join(d, 'pid.txt')
            open(p, 'w').write('%d\n' % (1000 + k))
            os.utime(p, (ep(starts[s][k]), ep(starts[s][k])))
        if not (variant in ('running', 'missing') and s == 's08' and k == 7):
            p = os.path.join(d, 'exit.txt')
            open(p, 'w').write('0\n')
            os.utime(p, (ep(ends[s][k]), ep(ends[s][k])))
    open(os.path.join(g, 'LAUNCH_RECEIPT_B0.json'), 'w').write(json.dumps({'B0_s': 0.0, 'B0_hour': 'standin'}))
    os.makedirs(os.path.join(g, 'merge'))
    for f, v in (('merge.start', 'standin'), ('merge.exit', '0'), ('s5.exit', '0')):
        open(os.path.join(g, 'merge', f), 'w').write(v + '\n')
os.makedirs(os.path.join(out, 'R'))
now = time.monotonic()
n = int(30 * 3600 / 0.82)
with open(os.path.join(out, 'R', 'timing_rank0.jsonl'), 'w', encoding='utf-8') as f:
    for i in range(n):
        f.write(json.dumps(dict(epoch=i // 20000, batch_idx=i % 20000, end_s=now - (n - 1 - i) * 0.82, batch_s=0.75,
                                before_batch_s=0.07)) + '\n')
print('STANDIN', out, variant, 'rows', n, 'ino', os.stat(os.path.join(out, 'R', 'timing_rank0.jsonl')).st_ino)
