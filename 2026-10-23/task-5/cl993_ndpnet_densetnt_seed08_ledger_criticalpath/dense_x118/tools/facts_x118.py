"""CL1017-06 derived numbers for the delivery, read from the pulled files. Usage: python -B facts_x118.py <results dir> <out (new)>
  overlap of the job (JOB_START..JOB_END in job.log) with DenseTNT 08 epoch 14 (from the epoch-13 log mtime to the epoch-14
  log mtime, both printed in job.log); rate ratios 118/133 from outputs/X118_SUMMARY_20261211.txt.
"""
import datetime, json, re, sys
from pathlib import Path

R, out = Path(sys.argv[1]), Path(sys.argv[2])
CP = Path(__file__).resolve().parents[2]
log = (R / 'job.log').read_text()
ts = lambda s: datetime.datetime.fromisoformat(s)
js, je = ts(re.search(r'^(\S+) JOB_START', log, re.M).group(1)), ts(re.search(r'^(\S+) JOB_END', log, re.M).group(1))
mt = [datetime.datetime.strptime(m.group(1)[:26], '%Y-%m-%d %H:%M:%S.%f').replace(tzinfo=js.tzinfo)
      for m in re.finditer(r'^EPOCH08_LOG_MTIME (\S+ \S+) \+0800$', log, re.M)]
e14s, e14e = mt[0], mt[1]
ov = (min(je, e14e) - max(js, e14s)).total_seconds()
summ = (CP / 'outputs/X118_SUMMARY_20261211.txt').read_text()
r118 = json.loads(re.search(r'^RATE_118 (\{.*\})$', summ, re.M).group(1))
r133 = json.loads(re.search(r'^RATE_133 (\{.*\})$', summ, re.M).group(1))
w = {k: float(re.search(rf'^RUN_{k} .* wall_s (\S+) ', summ, re.M).group(1)) for k in ('118', '133')}
lines = [f'JOB {js.isoformat()} .. {je.isoformat()} seconds {(je - js).total_seconds():.0f}',
         f'EPOCH14 {e14s.isoformat(timespec="seconds")} .. {e14e.isoformat(timespec="seconds")} seconds {(e14e - e14s).total_seconds():.0f}',
         f'OVERLAP_JOB_EPOCH14 seconds {ov:.0f} share_of_epoch14 {ov / (e14e - e14s).total_seconds():.3f}',
         f'RATE_RATIO_118_OVER_133 per_model_s {r118["forwards_per_model_s"] / r133["forwards_per_model_s"]:.3f} '
         f'per_wall_s {r118["forwards_per_wall_s"] / r133["forwards_per_wall_s"]:.3f}',
         f'WALL_RATIO_118_OVER_133 {w["118"] / w["133"]:.3f}']
body = '\n'.join(lines) + '\n'
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
