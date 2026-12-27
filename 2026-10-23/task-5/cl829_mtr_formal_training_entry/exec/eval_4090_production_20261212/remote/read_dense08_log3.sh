nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
cat > /tmp/mtr_read_dense08.py <<'PYEND'
"""Read-only: the per-step 'time3' entries of the DenseTNT 08 log around 14:15-14:22.  The log has no clock; positions are dated back
from now with the entry rate measured here over 40 s."""
import re
import time
F = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008/1'
R = re.compile(rb'time3 ([0-9.]+) secs')
def read():
    b = open(F, 'rb').read()
    return time.time(), [float(x) for x in R.findall(b)]
t0, a = read()
time.sleep(40)
t1, b = read()
rate = (len(b) - len(a)) / (t1 - t0)
print('entries', len(b), 'rate_per_s %.3f' % rate)
base = b[-30000:-6000]
m = sum(base) / len(base)
sd = (sum((x - m) ** 2 for x in base) / len(base)) ** .5
print('baseline mean %.4f sd %.4f over %d entries' % (m, sd, len(base)))
means = [sum(base[i:i + 100]) / 100 for i in range(0, len(base) - 99, 100)]
print('baseline 100-entry bins min %.4f max %.4f' % (min(means), max(means)))
n = len(b)
for i in range(n - 100 * 48, n - 99, 100):
    s = b[i:i + 100]
    print(time.strftime('%H:%M:%S', time.localtime(t1 - (n - i) / rate)), 'mean %.4f max %.2f' % (sum(s) / 100, max(s)))
PYEND
/home/thsxw/cl820/cl823/venv/bin/python -B /tmp/mtr_read_dense08.py
echo READ_DENSE3_DONE
