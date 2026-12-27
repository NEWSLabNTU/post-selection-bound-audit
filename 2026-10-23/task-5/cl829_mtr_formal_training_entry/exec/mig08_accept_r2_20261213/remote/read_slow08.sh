nvidia-smi --query-gpu=index,memory.used,utilization.gpu,clocks.sm,clocks.max.sm,clocks.mem,power.draw,power.limit,temperature.gpu,pstate,pcie.link.gen.current,pcie.link.width.current --format=csv
date -Is
nvidia-smi -q -i 0 -d PERFORMANCE,CLOCK | grep -E "Clocks|Slowdown|Cap|Idle|SM |Memory|Active|Applications|Violation" | head -40
echo "== host"; uptime; nproc; free -g | head -2; ps -eo pid,user:12,pcpu,pmem,etime,comm --sort=-pcpu | head -24
echo "== disk (sectors read, ms busy)"; awk '$3 ~ /^(nvme[0-9]n1|sd[a-z])$/ {print $3,$6,$13}' /proc/diskstats; sleep 5; echo after 5 s; awk '$3 ~ /^(nvme[0-9]n1|sd[a-z])$/ {print $3,$6,$13}' /proc/diskstats
/usr/bin/python3 -I -S -B - <<'PY'
import glob, json, statistics as st
B = '/tmp3/thsxw_mtr_formal/'
def rows(p):
    p, = glob.glob(p)
    return [json.loads(x) for x in open(p) if x.endswith('\n')]
sets = [('06 formal, first batches', B + 'runs/cl829-mtr-nuplan-s20261006-a0002/runs/*/timing_rank0.jsonl', 20, 10 ** 9),
        ('08 formal', B + 'runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl', 20, 10 ** 9),
        ('MIG acceptance native_a today', B + 'mig08_acceptance_20261213/native_a/runs/*/runs/*/timing_rank0.jsonl', 2, 10 ** 9),
        ('whole-card short native_a 12-02', B + 'nuplan_short_20261202_a/native_a/runs/*/runs/*/timing_rank0.jsonl', 2, 10 ** 9)]
n = None
data = {}
for name, p, a, z in sets:
    data[name] = rows(p)
n = len(data['08 formal'])
for name, p, a, z in sets:
    r = data[name][a:min(n, len(data[name]))]
    for k in ('batch_s', 'before_batch_s'):
        v = sorted(x[k] for x in r)
        print('%-34s %-15s n %d median %.3f mean %.3f p10 %.3f p90 %.3f' % (name, k, len(v), st.median(v), st.mean(v), v[len(v) // 10], v[9 * len(v) // 10]))
r = data['08 formal']
for k in range(0, len(r) - 25, 25):
    print('08 batches %d-%d: batch_s %.3f before %.3f' % (k, k + 24, st.mean(x['batch_s'] for x in r[k:k + 25]), st.mean(x['before_batch_s'] for x in r[k:k + 25])))
PY
date -Is
