"""CL992 supplement 01: two planning numbers read from stored sources only; writes nothing.
usage: python -I -B estimate_supplement_01.py <T5 root>
1. lzf size of the Wayformer WOMD training cache, with the ratio read from CL465 supplement 02 line 101
   (estimate_womd_wayformer.py hard-coded 6.70; this reads the source value).
2. A reference duration for the 142 seed-08 certificate, scaled from the seed-06 certificate pace that
   the ledger records as an inference (snapshot line 3630). Inference only.
"""
import os, re, sys
from datetime import datetime, timedelta

T5 = sys.argv[1]
P = lambda *a: os.path.join(T5, *a)

def line(path, n):
    with open(path, encoding='utf-8', errors='backslashreplace') as f:
        for i, s in enumerate(f, 1):
            if i == n:
                return s.rstrip('\n')
    raise SystemExit('line %d missing in %s' % (n, path))

src1 = P('cl465_a100_repack', 'REPORT_CL465_SUPPLEMENT_02.md')
s1 = line(src1, 101)
ratio = float(re.search(r'= (\d+\.\d+)，20 批', s1).group(1))
print('CL465 supp02 line 101 lzf ratio', ratio)
src2 = P('cl992_wayformer_womd_training_package', 'records', 'ESTIMATE_OUTPUT_02.txt')
s2 = line(src2, 13)
raw = int(s2.split()[-1])
print('ESTIMATE_OUTPUT_02 line 13 raw cache bytes', raw)
print('ESTIMATE lzf bytes at source ratio', round(raw / ratio))

src3 = P('cl992_wayformer_womd_training_package', 'records', 'LEDGER_SNAPSHOT_20261206.txt')
s3 = line(src3, 3630)
m = re.search(r'按 (\d+)/(\d+) 与 ~(\d+\.\d+) h', s3)
done, total, hours = int(m.group(1)), int(m.group(2)), float(m.group(3))
print('ledger line 3630 seed-06 certificate', done, 'of', total, 'windows in about', hours, 'h (ledger marks it inferred)')
full = total / done * hours
src4 = P('cl788_wayformer_ledger_stage_b', 'REPORT_S07_DISPOSITION_AND_S08_CERTIFICATE_LAUNCH_20261206.md')
hh, mm, ss = map(int, re.search(r'launched at (\d\d):(\d\d):(\d\d)', line(src4, 23)).groups())
print('C10 report line 23 seed-08 certificate launch', '%02d:%02d:%02d' % (hh, mm, ss), '2026-12-06 Taipei')
start = datetime(2026, 12, 6, hh, mm, ss)
print('INFERENCE seed-08 certificate hours at the seed-06 pace', round(full, 1), 'end about', (start + timedelta(hours=full)).strftime('%Y-%m-%d %H:%M'))
