"""CL522 sections 3.5 and 4: figures from saved records only.
 1. per batch: transfer time (pipeline log: start -> verified) and repack lag (142 mtimes: .verified -> .ok);
    is there time left for a hold once the watcher shows ok=19, if batch 20 was already waiting when batch 19 was verified?
 2. what a freeze still has to write: the g0001 manifest's bytes per row times the required record count.
 3. row 9 of report 06 section 7, verbatim from the file.
Not compared: batches without both a start and a verified line in the pipeline log, or with equal marker times (0001-0004 were seeded by hand)."""
import datetime
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
log = (H / 'raw/pipeline_local.log').read_text(encoding='utf-8', errors='replace')
f = (H / 'records/s09_facts_142_1.txt').read_text(encoding='utf-8')
ok = {p: int(t) for t, p in re.findall(r'^MARK (\d+) \S+/(\S+)\.ok$', f, re.M)}
ver = {p: int(t) for t, p in re.findall(r'^MARK (\d+) \S+/(\S+)\.verified$', f, re.M)}
xfer, start = {}, {}
for p, what, t in re.findall(r'^=== (train-\S+) (start|verified) (\S+)$', log, re.M):
    when = datetime.datetime.fromisoformat(t)
    if what == 'start':
        start.setdefault(p, when)
    elif p in start:
        xfer[p] = (when - start[p]).total_seconds() / 60
x, lag = [], []
for p in sorted(ok):
    a = xfer.get(p)
    b = (ok[p] - ver[p]) / 60 if ok[p] != ver[p] else None
    print('%s transfer_min=%s repack_lag_min=%s' % (p, '%.1f' % a if a is not None else '-', '%.1f' % b if b is not None else '-'))
    if a is not None:
        x.append(a)
    if b is not None:
        lag.append(b)
x.sort()
lag.sort()
print('transfer: n=%d min %d max %d min (outward)' % (len(x), math.floor(x[0]), math.ceil(x[-1])))
print('repack lag: n=%d min %d max %d min (outward)' % (len(lag), math.floor(lag[0]), math.ceil(lag[-1])))
late = [(a, b) for a in x for b in lag if a <= b + 10]
always = [(a, b) for a in x for b in lag if a <= b]
print('pairs where batch 20 is already verified before ok=19 can appear: %d of %d; allowing one watcher round (10 min): %d of %d'
      % (len(always), len(x) * len(lag), len(late), len(x) * len(lag)))
m = re.search(r'g0001 manifest bytes (\d+) rows (\d+)', f)
total = int(re.search(r'^TOTAL_RECORDS = (\d+)', (H / 'remote/launch_preconditions_v1.py').read_text(encoding='utf-8'), re.M).group(1))
print('freeze manifest estimate: %d MB (%s bytes / %s rows x %d)' % (math.ceil(int(m.group(1)) / int(m.group(2)) * total / 1e6), m.group(1), m.group(2), total))
r06 = (H / 'REPORT_CL471_SUPPLEMENT_06.md').read_text(encoding='utf-8').replace('\r\n', '\n')
print('ROW9 %s' % re.search(r'^\| 9 \|.*$', r06.split('## 7 ', 1)[1], re.M).group(0))
