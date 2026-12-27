"""Numbers of the CL1028 second return, all from records/OBSERVE_SEG1X_console.txt and the console of #7256."""
import datetime as dt, json, re, sys
from pathlib import Path
D = Path(__file__).resolve().parents[1]
a = re.sub(r'\r*\n', '\n', (D / 'records/OBSERVE_SEG1X_console.txt').read_bytes().decode('utf-8'))
b = re.sub(r'\r*\n', '\n', Path(sys.argv[1]).read_bytes().decode('utf-8'))
h = json.loads(a[a.index('{\n "batch"'):a.index('\n}\n', a.index('{\n "batch"')) + 2])
n = h['windows']
for k in ('reference', 'same_batches_again', 'one_window_per_batch'):
    print('pass %s seconds %.1f windows_per_second %.1f' % (k, h['seconds'][k], n / h['seconds'][k]))
for k in ('peak_allocated_bytes', 'peak_reserved_bytes'):
    print('%s %d MiB %.1f' % (k, h[k], h[k] / 2**20))
fit = dt.datetime.fromisoformat(json.loads(re.search(r'\{"ended_at".*\}', b).group(0))['ended_at'])
ev = [json.loads(x) for x in a.splitlines() if x.startswith('{"') and '"kind"' in x]
t = dt.datetime.fromisoformat
launch = t([e for e in ev if e['kind'] == 'launch' and e['segments'] == 1][0]['time'])
end = t([e for e in ev if e['kind'] == 'segment_end'][0]['time'])
later = t([e for e in ev if e['kind'] == 'launch' and e['segments'] == 12][0]['time'])
print('fit end to launch %.0f s' % (launch - fit).total_seconds())
print('launch to sealed %.0f s' % (end - launch).total_seconds())
print('sealed to launch of the later chain %.0f s' % (later - end).total_seconds())
run = a[a.index('CARD running'):a.index('CARD after')]
free = [int(x) for x in re.findall(r'^\d+ MiB, (\d+) MiB', run, re.M)]
ours = [int(x) for x in re.findall(r'thsxw\s+(\d+) MiB', run)]
print('readings %d lowest free %d MiB highest of ours %d MiB' % (len(free), min(free), max(ours)))
others = []
for s in run.split('CARD running')[1:]:
    others.append(sum(int(x) for x in re.findall(r'waynecheng191\s+(\d+) MiB', s)))
print('others at the first reading %d MiB highest %d MiB' % (others[0], max(others)))
p = h['peak_reserved_bytes']
thr = [e for e in ev if e['kind'] == 'threshold'][0]
raw = -(-p // 2**20) + thr['context_mib'] + thr['margin_mib']
calc = -(-raw // 16) * 16
print('threshold before rounding %d, up to a multiple of 16 %d' % (raw, calc))
print('threshold recomputed %d recorded %d %s' % (calc, thr['min_free_mib'], 'equal' if calc == thr['min_free_mib'] else 'DIFFERENT'))
c = re.findall(r'^(\S+) actions (\d+) of (\d+), ([\d.]+) per second', b, re.M)[-1]
print('ledger %s of %s at %s per second, whole ledger %.0f min' % (c[1], c[2], c[3], int(c[2]) / float(c[3]) / 60))
