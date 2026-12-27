nvidia-smi --query-gpu=index,memory.used,utilization.gpu,clocks.sm --format=csv
date -Is
df -h /tmp3 | tail -1; findmnt -no SOURCE,FSTYPE -T /tmp3/thsxw_mtr_formal; lsblk -o NAME,ROTA,SIZE,TYPE,MODEL | head -12
snap() { awk '$3=="sdc"{print "sdc sectors_read",$6,"sectors_written",$10,"busy_ms",$13}' /proc/diskstats; for n in cl829-mtr-nuplan-s20261008/MTR_NUPLAN womd-s20261008-v1-application-corrected; do for q in $(pgrep -f $n); do awk '/^read_bytes/{print $2}' /proc/$q/io; done | awk -v n=$n '{a+=$1}END{print n, "processes", NR, "read_bytes", a}'; done; }
snap; date +%T.%N; sleep 20; snap; date +%T.%N
/usr/bin/python3 -I -S -B - <<'PY'
import glob, json, statistics as st
B = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s%s/runs/*/timing_rank0.jsonl'
def rows(tag, limit):
    p, = glob.glob(B % tag)
    out = []
    for x in open(p):
        if x.endswith('\n'):
            out.append(json.loads(x))
        if len(out) >= limit:
            break
    return out
b = rows('20261008-a0001', 10 ** 9)
a = rows('20261006-a0002', len(b))
for s in range(0, len(b) - 50, 50):
    f = lambda r: (r[s + 50]['end_s'] - r[s]['end_s']) / 50
    print('batches %4d-%4d: 08 %.3f s/batch, 06 %.3f' % (s, s + 50, f(b), f(a)))
s = (b[-1]['end_s'] - b[20]['end_s']) / (len(b) - 21)
print('08 from batch 20 to %d: %.4f s/batch; 06 same %.4f; linear 40 epochs %.1f h' % (len(b) - 1, s, (a[-1]['end_s'] - a[20]['end_s']) / (len(a) - 21), s * 11029 * 40 / 3600))
PY
date -Is
